//
//  E+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias ECoreDataPropertiesSet = NSSet

extension E {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<E> {
        return NSFetchRequest<E>(entityName: "E")
    }

    @NSManaged public var description: String?
    @NSManaged public var hasChanges: String?
    @NSManaged public var objectID: String?

}

extension E : Identifiable {

}
