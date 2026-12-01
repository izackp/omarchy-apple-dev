//
//  Foo+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Foo+CoreDataProperties.h"

@implementation Foo (CoreDataProperties)

+ (NSFetchRequest<Foo *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"Bar"];
}

@dynamic a;

@end
