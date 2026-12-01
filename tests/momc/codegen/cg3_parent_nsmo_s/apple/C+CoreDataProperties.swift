//
//  C+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias CCoreDataPropertiesSet = NSSet

extension C {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<C> {
        return NSFetchRequest<C>(entityName: "C")
    }

    @NSManaged public var c: String?

}
