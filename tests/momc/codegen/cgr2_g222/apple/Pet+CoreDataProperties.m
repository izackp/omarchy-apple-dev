//
//  Pet+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Pet+CoreDataProperties.h"

@implementation Pet (CoreDataProperties)

+ (NSFetchRequest<Pet *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"Pet"];
}

@dynamic name;
@dynamic items;
@dynamic beta;

@end
