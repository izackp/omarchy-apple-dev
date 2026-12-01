//
//  Vendor+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Vendor+CoreDataProperties.h"

@implementation Vendor (CoreDataProperties)

+ (NSFetchRequest<Vendor *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"Vendor"];
}

@dynamic identifier;
@dynamic name;

@end
