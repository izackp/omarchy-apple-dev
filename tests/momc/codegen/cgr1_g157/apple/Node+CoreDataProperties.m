//
//  Node+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Node+CoreDataProperties.h"

@implementation Node (CoreDataProperties)

+ (NSFetchRequest<Node *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"Node"];
}

@dynamic count5;
@dynamic items;
@dynamic date;

@end
